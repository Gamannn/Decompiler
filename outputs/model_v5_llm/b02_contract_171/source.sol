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
    uint256[2] public getPoolBalances;
    uint256[2] public getEther;
    uint256 public getPEG;
    uint256 public getOraclePriceETH_USD;
    uint256 public getNextPriceAdjustmentTime;
    mapping(address => uint) balances;
    mapping(address => mapping(address => uint)) allowed;
    address private uniswapPair;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        buyTokens();
    }
    function buyTokens() private returns (uint256){
        uint256 tokenAmount = msg.value.mul(10**18).div(getPEG);
        getPEG = getPEG.sub(tokenAmount);
        balances[address(this)] = balances[address(this)].sub(tokenAmount);
        balances[msg.sender] = balances[msg.sender].add(tokenAmount);
        emit Transfer(address(this), msg.sender, tokenAmount);
        emit Transfer(address(this), msg.sender, tokenAmount);

        if(now>=getNextPriceAdjustmentTime()){
            getPriceQuoteToSet();
        }
        return tokenAmount;
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function dumpContractCode() external view returns (bytes memory o_code) {
        address _addr = address(this);

        assembly {

            let size := extcodesize(_addr)

            o_code := mload(0x40)

            extcodecopy(_addr, o_code, 0, size)
        }
    }
    function totalSupply() public view returns (uint) {
        return _totalSupply;
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        require(to != address(0x00) && to != address(this));
        balances[from] = balances[from].sub(tokens);
        allowed[from][msg.sender] = allowed[from][msg.sender].sub(tokens);
        balances[to] = balances[to].add(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function burn(uint256 tokens) public returns (bool success) {
        _totalSupply -= tokens;
        balances[msg.sender] -= balances[msg.sender].sub(tokens);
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
    function transfer(address to, uint tokens) public returns (bool success) {
        require(to != address(0));
        if (to == address(this)) {
           mintToCaller(tokens);
           return true;
        } else {
            balances[msg.sender] = balances[msg.sender].sub(tokens);
            balances[to] = balances[to].add(tokens);
            emit Transfer(msg.sender, to, tokens);
            address payable addr = msg.sender;
            addr.transfer(getEther[0]);
            return true;
        }
    }
    function mintToCaller(uint256 amount) private {
        uint256[3] memory ratios = [
        getPoolBalances[0].mul(1 ether),
        getPoolBalances[1].mul(1 ether),
        address(this).balance.mul(1 ether)
        ];

        uint256 totalRatios = ratios[0].add(ratios[1]).add(ratios[2]);

        uint256 pegValue = amount.mul(1 ether);

        uint256 ethAmount = pegValue.mul(ratios[2]) / totalRatios;
        uint256 poolRatio = ratios[0].add(ratios[1]);
        uint256 pegMinted = ethAmount.mul(totalRatios) / poolRatio;

        getPoolBalances[0] = ratios[0].add(amount);
        getPoolBalances[1] = ratios[1].add(pegMinted.sub(amount));

        balances[msg.sender] = balances[msg.sender].add(amount);
        emit Transfer(address(this), msg.sender, amount);
        msg.sender.transfer(ethAmount);
    }
    function inflateEtherPool() public payable returns(bool success){
       return true;
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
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

// dropped 1 malformed fragment(s) from the model output
