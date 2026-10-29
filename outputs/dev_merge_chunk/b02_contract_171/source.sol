pragma solidity ^0.5.1;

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

interface OracleInterface {
    function getLatestPrice() external view returns (
      uint256 price,
      uint256 roundID,
      uint256 startedAt,
      uint256 reportedAt,
      uint256 answeredInRound
    );
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes memory data) external;
}

contract PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public totalSupply;
    uint public getPEG;
    uint public getOraclePriceETH_USD;
    uint public getNextPriceAdjustmentTime;
    mapping(address => uint) public balanceOf;
    mapping(address => mapping(address => uint)) public allowance;
    address payable private etherPool;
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
    function buyTokens() private returns (uint256) {
        uint256 tokensReceived = msg.value.mul(10**decimals).div(10**12);

        balanceOf[address(this)] = balanceOf[address(this)].sub(tokensReceived);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokensReceived);

        emit EtherPurchase(msg.sender, msg.value, tokensReceived);
        emit Transfer(address(this), msg.sender, tokensReceived);

        if (now < getNextPriceAdjustmentTime.add(getPEG)) {
            updateOraclePrice();
        }

        return tokensReceived;
    }
    function updateOraclePrice() private returns (uint256) {
        OracleInterface oracle = OracleInterface(0xFEB4acfFfb1F8E855BDDaDA3295E832317C4dABf);
        (uint256 price,) = oracle.getLatestPrice();

        getOraclePriceETH_USD = price;

        return price;
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function dumpContractCode() external view returns(bytes memory) {
        return assembly {
          let length := extcodesize(address)
          let ptr := mload(0x40)
          mstore(ptr, length)
          extcodecopy(address, add(ptr, 0x20), 0, length)
          return(add(ptr, 0x20), add(ptr, 0x20+length))
        }
    }
    function transferFrom(address from, address to, uint tokens) public override returns (bool success) {
        require(to != address(0) && to != address(this));
        balanceOf[from] = balanceOf[from].sub(tokens);
        allowance[from][msg.sender] = allowance[from][msg.sender].sub(tokens);
        balanceOf[to] = balanceOf[to].add(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function burn(uint256 tokens) public returns (bool success) {
        totalSupply = totalSupply.sub(tokens);
        balanceOf[msg.sender] -= tokens;
        emit Transfer(msg.sender, address(0), tokens);
        return true;
    }
    function getPoolBalances() public view returns (uint ethBalance, uint pegBalance) {
        ethBalance = address(this).balance;
        pegBalance = balanceOf[address(this)];
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        require(to != address(0));
        if (to == address(this)) {
            return burn(tokens);
        } else {
            balanceOf[msg.sender] = balanceOf[msg.sender].sub(tokens);
            balanceOf[to] = balanceOf[to].add(tokens);
            emit Transfer(msg.sender, to, tokens);
            return true;
        }
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function inflateEtherPool() public view returns(bool){
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        require(tokenAddress != address(this));
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function getEther(uint amountInWei) public returns (bool success, uint amountOutWei) {
        amountOutWei = amountInWei.add(1000000).mul(amountInWei).div(10**6).mul(address(this).balance).div(10**6);
        balanceOf[address(this)] = balanceOf[address(this)].add(amountInWei.mul(-1));
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amountInWei);
        emit Transfer(address(this), msg.sender, amountInWei);
        emit Transfer(address(this), msg.sender, amountOutWei);

        msg.sender.transfer(amountOutWei);
        if (now < getNextPriceAdjustmentTime + getPEG) {
            getPrice();
        }
        return (true, amountOutWei);
    }
    function getPrice() private returns (uint price) {
        uint peg = getPEG;
        uint oraclePrice = getOraclePriceETH_USD;
        uint nextPriceAdjustmentTime = getNextPriceAdjustmentTime;
        uint timeLeft = nextPriceAdjustmentTime - now;
        uint numerator = oraclePrice.mul(peg).mul(timeLeft);
        uint denominator = 10**18 * 3600 * 24 * 365;
        price = numerator.div(denominator);
        if (price > oraclePrice.mul(2)) {
            price = oraclePrice.mul(2);
        } else if (price < oraclePrice.mul(0.5)) {
            price = oraclePrice.mul(0.5);
        }
        getPEG = price;
        getNextPriceAdjustmentTime = now + timeLeft;
        return price;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

