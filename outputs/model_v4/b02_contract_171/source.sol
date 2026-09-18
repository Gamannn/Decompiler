pragma solidity ^0.5.11;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return sub(a, b, "SafeMath: subtraction overflow");
    }

    function sub(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b <= a, errorMessage);
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return div(a, b, "SafeMath: division by zero");
    }

    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {

        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        return mod(a, b, "SafeMath: modulo by zero");
    }

    function mod(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b != 0, errorMessage);
        return a % b;
    }
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes calldata data) external;
}

contract PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint _totalSupply;
    uint256 public totalSupply;
    uint256 public getPEG;
    uint256 public getOraclePriceETH_USD;
    uint256 public getNextPriceAdjustmentTime;
    uint256[3] public getPoolBalances;
    mapping(address => uint) balances;
    mapping(address => mapping(address => uint)) allowed;
    address payable wallet;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function buyTokens(uint256 _ether) public payable returns (uint256 value){
        address payable _customerAddress = msg.sender;
        uint256 _eth = _ether.mul(1e18);

        uint256 _value = (_eth.mul(getPEG)).div(1e18);

        balances[address(this)] = balances[address(this)].sub(_value);
        balances[_customerAddress] = balances[_customerAddress].add(_value);

        emit Transfer(address(this), _customerAddress, _value);
        emit Transfer(_customerAddress, address(this), _value);

        if(now < getNextPriceAdjustmentTime){
            update();
        }
        return _value;
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function dumpContractCode() external view returns(bytes memory){
        return assembly {
            let length := extcodesize(address(this))
            let ptr := mload(0x40)
            extcodecopy(address(this), ptr, 0, length)
            mstore(ptr, length)
            mstore(add(ptr, 0x20), length)
            return(ptr, add(ptr, add(length, 0x20)))
        }
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        require(to != address(0x0000000000000000000000000000000000000000) && to != address(this));
        balances[from] = balances[from].sub(tokens);
        allowed[from][msg.sender] = allowed[from][msg.sender].sub(tokens);
        balances[to] = balances[to].add(tokens);
        emit Transfer(from, to, tokens);

        return true;
    }
    function burn(uint256 tokens) public returns (bool success) {
        _totalSupply -= tokens;

        balances[msg.sender] = balances[msg.sender].sub(tokens);

        emit Transfer(msg.sender, address(0), tokens);
        return true;
    }
    function balanceOf(address tokenOwner) public view returns (uint balance) {
        return balances[tokenOwner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function inflateEtherPool() public view returns(bool){
    }
    function approveAndCall(address spender, uint256 tokens, bytes memory data) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address tokenOwner, address spender) public view returns (uint remaining) {
        return allowed[tokenOwner][spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

// dropped 4 malformed fragment(s) from the model output
