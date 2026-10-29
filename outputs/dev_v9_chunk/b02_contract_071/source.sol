pragma solidity ^0.5.11;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {

        c = a + b;
        require(c >= a);
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        require(c / a == b);
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b > 0);
        c = a / b;
    }
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes calldata data) external;
}

contract AhooleeToken {
    using SafeMath for uint256;
    address payable public owner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public _totalSupply;
    uint public currentSupply;
    uint256 private constant TOKEN_RATIO = 10**18;
    mapping(address => uint) public balanceOf;
    mapping(address => mapping(address => uint)) public allowance;
    uint256 public weiDeposited;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint tokens) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function totalSupply() public view returns (uint) {
        return _totalSupply;
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        require(balanceOf[from] >= tokens && allowance[from][msg.sender] >= tokens && tokens > 0, "Invalid tokens amount");
        require(to != address(0), "No burning allowed");
        require(from != address(0), "Transfers to the zero address are not allowed.");
        uint256 fee = tokens.div(50);
        uint256 taxedAmount = tokens.sub(fee);
        _transfer(from, to, taxedAmount);
        _transfer(from, address(0), fee);
        return true;
    }
    function _transfer(address from, address to, uint256 tokens) internal returns (bool success) {
        require(currentSupply.add(tokens).sub(balanceOf[from]) >= balanceOf[to], "Insufficient funds");
        balanceOf[from] -= tokens;
        balanceOf[to] += tokens;
        emit Transfer(from, to, tokens);
        return true;
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);

        uint256 tokens = msg.value;
        tokens = weiToTokens(tokens);
        require(currentSupply.add(tokens) <= _totalSupply,"Purchase amount exceeds remaining supply");
        require(tokens > 0);
        emit Transfer(address(0), msg.sender, tokens);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokens);
        currentSupply = currentSupply.add(tokens);
        weiDeposited = weiDeposited.add(msg.value);
    }
    function weiToTokens(uint256 value) public view returns (uint256 tokens) {
        if ((currentSupply == 0) || (weiDeposited == 0)) {
            return value;
        } else {
            if ((weiDeposited == 0) || (currentSupply == 0) || (value == 0)) {
                return 0;
            } else {
                return value.mul(currentSupply).div(weiDeposited);
            }
        }
    }
    function tokensToWei(uint256 amount) public view returns (uint256 ethAmount) {
        if ((weiDeposited == 0) || (currentSupply == 0)) {
            return 0;
        } else {
            return (amount.mul(weiDeposited).div(currentSupply)).sub(amount.mul(50).div(5000));
        }
    }
    function purchaseEth(uint256 value) public {
        require(value > 0);

        uint256 tokenBought = tokensToWei(value);
        require(tokenBought > 0);

        emit Transfer(msg.sender, address(0), value);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(value);
        currentSupply = currentSupply.sub(value);
        msg.sender.transfer(tokenBought);
        weiDeposited = weiDeposited.sub(tokenBought);
    }
    function _currentSupply() external view returns (uint) {
        return currentSupply;
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        require(balanceOf[msg.sender] >= tokens && tokens > 0, "Invalid token amount");
        require(to != address(0), "No burning allowed");
        require(msg.sender != address(0), "Transfer from the zero address");

        uint fee = tokens.div(100).mul(32);
        uint taxedAmount = tokens.sub(fee);

        _transfer(msg.sender, to, taxedAmount);
        _transfer(msg.sender, address(0), fee);

        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function sellAllTokens() public {
        sellTokens(balanceOf[msg.sender]);
    }
    function sellTokens(uint amount) private {
        require(amount > 0);
        uint value = weiToTokens(amount);
        require(value > 0);

        emit Transfer(msg.sender, address(0), amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        currentSupply = currentSupply.sub(amount);
        msg.sender.transfer(value);
        weiDeposited = weiDeposited.sub(value);
    }
}

