pragma solidity ^0.4.18;

contract TokenERC20 {;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Interface
{
    function transfer(address to, uint256 tokens) public returns (bool success);
}

contract Bitcratic {
    function calculateTokenBuyInternal(uint256 eth, uint256 contractBalance, uint256 tokenBalance, uint256 tokenPriceInitial, uint256 magnitude) internal view returns (uint256);
    function calculateTokenSell(uint256 value) internal view returns (uint256);
    uint256 constant internal tokenPriceInitial_        = 0.0000001 ether;
    uint256 constant internal tokenPriceIncremental_    = 0.00000001 ether;
    uint256 constant internal magnitude_                = 2**64;
    address owner_;
    mapping(address => uint256) balances_;
    uint256 totalSupply_;
    uint256 constant internal tokenPriceInitial_Simple_ = 0.0000001 ether;
    uint256 constant internal tokenPriceIncremental_Simple_ = 0.00000001 ether;
    uint256 constant internal magnitude_Simple_         = 2**64;
    uint256 constant internal tokenPriceInitial_Calculate_ = 0.0000001 ether;
    uint256 constant internal tokenPriceIncremental_Calculate_ = 0.00000001 ether;
    uint256 constant internal magnitude_Calculate_      = 2**64;
    uint256 constant internal tokenPriceInitial_Calculate_Token_ = 0.0000001 ether;
    uint256 constant internal tokenPriceIncremental_Calculate_Token_ = 0.00000001 ether;
    uint256 constant internal magnitude_Calculate_Token_= 2**64;
    uint256 constant internal tokenPriceInitial_Calculate_Buy_ = 0.0000001 ether;
    uint256 constant internal tokenPriceIncremental_Calculate_Buy_ = 0.00000001 ether;
    uint256 constant internal magnitude_Calculate_Buy_   = 2**64;
    uint256 constant internal tokenPriceInitial_Calculate_Sell_ = 0.0000001 ether;
    uint256 constant internal tokenPriceIncremental_Calculate_Sell_ = 0.00000001 ether;
    uint256 constant internal magnitude_Calculate_Sell_  = 2**64;
    event onTokenPurchase(
        address indexed customerAddress,
        uint256 incomingEthereum,
        uint256 tokensMinted
    );
    event onTokenSell(
        address indexed customerAddress,
        uint256 tokensBurned,
        uint256 ethereumEarned
    );
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 tokens
    );
    modifier onlyOwner()
    {
        require(msg.sender == owner_);
        _;
    }

    function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public
    {
        TokenERC20 token = TokenERC20(_token);
        require(token.transferFrom(_from, this, _value));
        assert(owner_.send(calculateTokenSell(_value)));
        emit onTokenSell(_from, _value, calculateTokenSell(_value));
    }
    function buyTokens()
        payable
    public
    {
        require(ERC20Interface(owner_).totalSupply() != 0);

        uint256 tokenValue = msg.value;
        uint256 balance = this.balance - msg.value;

        uint256 tokensBought = calculateTokenBuy(tokenValue, balance);

        ERC20Interface(owner_).transfer(msg.sender, tokensBought);

        onTokenPurchase(msg.sender, msg.value, tokensBought);
    }
    function calculateTokenBuySimple(uint256 eth)
        public
        view
        returns(uint256)
    {
        return calculateTokenBuy(eth, SafeMath.sub(this.balance, eth));
    }
    function()
    public
    payable
    {
    }
    function getBalance()
        public
        view
        returns(uint256)
    {
        return this.balance;
    }
    function calculateTrade(
        uint256 rt,
        uint256 rs,
        uint256 bs
    )
        public
        view
        returns(uint256)

    {
        return SafeMath.div(SafeMath.mul( SafeMath.add(bs,rt), SafeMath.div(rs, SafeMath.add(rt,rs)) ),magnitude_);
    }
    function getTokenBalance()
        public
        view
        returns(uint256)
    {
        return ERC20Interface(owner_).balanceOf(this);
    }
    function calculateTokenBuy(uint256 eth,uint256 contractBalance) public view returns(uint256)
    {
        return calculateTokenBuyInternal(eth, SafeMath.sub(contractBalance,SafeMath.add(getTokenBalance(),SafeMath.mul(tokenPriceInitial_,magnitude_))));
    }
    function sqrt(uint x) internal pure returns (uint y) {
        uint z = (x + 1) / 2;
        y = x;
        while (z < y) {
            y = z;
            z = (x / z + z) / 2;
        }
    }
}


// dropped 2 malformed fragment(s) from the model output
