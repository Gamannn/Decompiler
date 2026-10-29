pragma solidity ^0.5.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes calldata _extraData) external; }

contract TokenERC20 {
    using SafeMath for uint256;
    address payable public owner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    uint256 public currentSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public weiDeposited;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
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
        require(_to != address(0), 'No burning allowed');
        require(_from != address(0), 'Invalid address');

        uint256 fee = _value.div(100);
        uint256 taxedValue = _value.sub(fee);

        _transfer(_from, _to, taxedValue);
        _transfer(_from, address(0), fee);

        return true;
    }
    function _transfer(address payable _from, address payable _to, uint256 _value) internal {

        require(_to != address(0x0));

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);
        uint256 amount = weiToTokens(msg.value);
        require(currentSupply.add(amount) <= totalSupply, "Not enough tokens left");
        require(amount > 0);
        emit Transfer(address(0), msg.sender, amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);
        currentSupply = currentSupply.add(amount);
        weiDeposited = weiDeposited.add(msg.value);
    }
    function _totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function weiToTokens(uint256 _wei) public view returns (uint256) {
        if (currentSupply == 0 && weiDeposited == 0) {
            return _wei;
        } else if (weiDeposited != 0 && currentSupply != 0) {
            if (_wei == 0) {
                return 0;
            }
            return _wei.mul(currentSupply).div(weiDeposited);
        }
    }
    function tokensToWei(uint256 amount) public view returns (uint256){
        if(amount==0 || weiDeposited==0 || currentSupply==0){return 0;}
        else{return amount.mul(weiDeposited).div(currentSupply).sub(amount.div(50));}
    }
    function purchaseEth(uint256 amount) public{
        require(amount>0);
        uint256 eth= tokensToWei(amount);
        require(eth>0);
        emit Transfer(msg.sender, address(0), amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(eth);
        weiDeposited = weiDeposited.sub(eth);
    }
    function _currentSupply() public view returns (uint256) {
        return currentSupply;
    }
    function transfer(address to, uint256 value) external returns (bool success) {
        require(balanceOf[msg.sender] >= value && value > 0, "Invalid amount");
        require(to != address(0), "No burning allowed");

        require(msg.sender != address(0), "Transfer from the zero address is not permitted.");
        uint256 tokenAmount = value.div(100).mul(value);
        _transfer(msg.sender, address(0), tokenAmount.sub(value));
        _transfer(msg.sender, to, value);
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        tokenRecipient(_spender).receiveApproval(msg.sender, _value, address(this), _extraData);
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

