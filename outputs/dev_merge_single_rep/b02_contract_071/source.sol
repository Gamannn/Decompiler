pragma solidity ^0.5.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes calldata data) external;
}

contract TokenERC20 {
    using SafeMath for uint256;
    address payable public owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public currentSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event PurchaseToken(address indexed buyer, uint256 ethAmount, uint256 tokenAmount);
    event SellToken(address indexed seller, uint256 ethAmount, uint256 tokenAmount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[_from] >= _value && allowance[_from][msg.sender] >= _value && _value > 0, "Not enough tokens available");
        require(_to != address(0), "No burning allowed");
        require(_from != address(0), "Invalid address");

        uint256 fee = _value.div(100);
        uint256 taxedValue = _value.sub(fee);

        _transfer(_from, _to, taxedValue);
        _transfer(_from, address(0), fee);

        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {

        require(_to != address(0x0));

        require(balanceOf[_from] >= _value);

        balanceOf[_from] = balanceOf[_from].sub(_value);

        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);

        uint256 amount = weiToTokens(msg.value);

        require(currentSupply.add(amount) <= totalSupply, "Purchase exceeds remaining supply");

        require(amount > 0);

        emit Transfer(address(0), msg.sender, amount);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);

        currentSupply = currentSupply.add(amount);

        weiDeposited() += msg.value;
    }
    function _totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function weiToTokens(uint256 ethAmount) public view returns (uint256) {
        if (totalSupply == 0 || currentSupply == 0) {
            return ethAmount;
        } else {
            if (currentSupply != 0 && totalSupply != 0 && ethAmount != 0) {
                return ethAmount.mul(currentSupply).div(totalSupply);
            } else {
                return 0;
            }
        }
    }
    function weiDeposited() public view returns (uint256 amount) {
        return address(this).balance.sub(currentSupply.mul(1 ether));
    }
    function tokensToWei(uint256 amount) public view returns (uint256) {
        if(amount == 0 || weiDeposited() == 0 || currentSupply == 0){
            return 0;
        }else{
            return amount.mul(weiDeposited()).div(currentSupply).sub(amount.mul(50).div(100));
        }
    }
    function purchaseEth(uint256 amount) public {
        require(amount > 0);
        uint256 weiAmount = weiToTokens(amount);
        require(weiAmount > 0);

        emit Transfer(msg.sender, address(0), amount);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);

        msg.sender.transfer(weiAmount);

        totalSupply = totalSupply.sub(weiAmount);
    }
    function _currentSupply() public view returns (uint256) {
        return currentSupply;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value && _value > 0, "Invalid amount");
        require(_to != address(0), "No burning allowed");
        require(msg.sender != address(0), "Transfer from the zero address");

        uint256 fee = _value.div(100);
        uint256 taxedValue = _value.sub(fee);

        _transfer(msg.sender, _to, taxedValue);
        _transfer(msg.sender, address(0), fee);

        return true;
    }
    function approveAndCall(address spender, uint256 tokens, bytes memory data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);

        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function sellAllTokens() public {
        sellTokens(balanceOf[msg.sender]);
    }
    function sellTokens(uint256 amount) internal {
        require(amount > 0);
        uint256 weiAmount = tokensToWei(amount);
        require(weiAmount > 0);

        emit Transfer(msg.sender, address(0), amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(weiAmount);
        weiDeposited = weiDeposited.sub(weiAmount);
    }
}

